# Todo CLI Application

A colorful command-line interface application for managing todo tasks with in-memory storage, featuring emojis and color-coded interface.

## Features

- 📝 Add new tasks with title and description
- 📋 View all tasks with status indicators
- ✅ Mark tasks as complete/incomplete
- 📝 Update existing task details
- 🗑️ Delete tasks by ID
- Input validation and error handling
- 🎨 Colorful interface with emojis for better user experience
- ✅ Color-coded status indicators (green for completed, yellow for pending)

## Requirements

- Python 3.8 or higher

## Setup

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application using Python

## Usage

To run the application:

```bash
python src/main.py
```

Or directly:

```bash
python src/cli/menu.py
```

## Features Overview

1. **➕ Add Task**: Create new todo items with title and description
2. **📋 View Tasks**: Display all tasks with their status and color-coded indicators
3. **✅ Mark Complete**: Toggle task completion status (with visual indicators)
4. **📝 Update Task**: Modify existing task details by ID
5. **🗑️ Delete Task**: Remove tasks by ID with confirmation

## Interface Highlights

- 🎨 **Color-coded interface**: Green for success, red for errors, blue for info
- 😊 **Emoji-enhanced experience**: Visual cues for better usability
- 🚀 **Intuitive menu system**: Easy navigation between features
- ⚡ **Responsive feedback**: Clear status messages and validation

## Project Structure

```
src/
├── main.py              # Main application entry point
├── models/
│   └── task.py          # Task data model and TaskList management
├── services/
│   └── task_service.py  # Business logic for task operations
└── cli/
    └── menu.py          # CLI interface and user interaction handlers
```

## Architecture

- **Models**: Handle data representation (Task model)
- **Services**: Contain business logic (TaskService)
- **CLI**: Handle user interface and interaction (TodoCLI) with colors and emojis

## Data Model

- Each task has a unique ID, title, description, and completion status
- Tasks are stored in-memory only during the session
- Data is lost when the application terminates
- Automatic fallback for systems that don't support emojis or colors