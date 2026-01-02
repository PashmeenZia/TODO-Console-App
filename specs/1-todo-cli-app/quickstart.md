# Quickstart Guide: Todo CLI Application

## Phase 1 Output

### Getting Started

#### Prerequisites
- Python 3.8 or higher
- No external dependencies required

#### Installation
1. Clone or download the repository
2. Navigate to the project directory

#### Running the Application
```bash
python src/main.py
```

Or alternatively:
```bash
python src/cli/menu.py
```

### Basic Usage

#### Main Menu
When the application starts, you'll see the main menu:
```
           TODO CLI APPLICATION
==================================================
1. Add Task
2. View All Tasks
3. Mark Task as Complete/Incomplete
4. Update Task
5. Delete Task
6. Exit
==================================================
```

#### Adding a Task
1. Select option 1 from the menu
2. Enter the task title when prompted
3. Enter the task description (optional)
4. The task will be created with a unique ID

#### Viewing Tasks
1. Select option 2 from the menu
2. All tasks will be displayed with their ID, title, description, and status

#### Marking Tasks Complete/Incomplete
1. Select option 3 from the menu
2. The system will show available tasks
3. Enter the ID of the task you want to toggle
4. The task status will change from complete to incomplete or vice versa

#### Updating a Task
1. Select option 4 from the menu
2. The system will show available tasks
3. Enter the ID of the task you want to update
4. Enter new values for title and description (or leave blank to keep current values)

#### Deleting a Task
1. Select option 5 from the menu
2. The system will show available tasks
3. Enter the ID of the task you want to delete
4. Confirm the deletion when prompted

### Error Handling
- Empty or invalid inputs will show appropriate error messages
- Invalid task IDs will be caught and reported
- The application will continue running after errors

### Data Persistence
- All data is stored in memory only
- Tasks are lost when the application exits
- No permanent storage is used (as per Phase I requirements)