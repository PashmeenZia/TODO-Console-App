"""
CLI menu for the Todo CLI application
Handles user interaction and command routing
"""

from src.services.task_service import TaskService
from src.models.task import Task
from typing import Optional
import sys


class TodoCLI:
    """
    CLI interface for the Todo application with colors and emojis
    """
    def __init__(self):
        self.task_service = TaskService()
        # Check if terminal supports colors
        self.use_colors = self._supports_colors()

    def _supports_colors(self) -> bool:
        """
        Check if the terminal supports colors
        """
        try:
            # Check if running in a terminal that supports colors
            return sys.stdout.isatty()
        except:
            return False

    def _colorize(self, text: str, color_code: str) -> str:
        """
        Add color to text if supported
        """
        if self.use_colors:
            try:
                return f"\033[{color_code}m{text}\033[0m"
            except UnicodeEncodeError:
                # Fallback if color codes can't be displayed
                return text
        return text

    def _has_emoji_support(self) -> bool:
        """
        Check if the terminal supports emojis
        """
        try:
            # Test if we can print a simple emoji
            test_emoji = "📝"
            print(test_emoji, end='', flush=True)
            # Clear the test character
            print('\b', end='', flush=True)
            return True
        except UnicodeEncodeError:
            return False

    def _green(self, text: str) -> str:
        """Green text"""
        return self._colorize(text, "32")

    def _red(self, text: str) -> str:
        """Red text"""
        return self._colorize(text, "31")

    def _yellow(self, text: str) -> str:
        """Yellow text"""
        return self._colorize(text, "33")

    def _blue(self, text: str) -> str:
        """Blue text"""
        return self._colorize(text, "34")

    def _cyan(self, text: str) -> str:
        """Cyan text"""
        return self._colorize(text, "36")

    def _bold(self, text: str) -> str:
        """Bold text"""
        if self.use_colors:
            try:
                return f"\033[1m{text}\033[0m"
            except UnicodeEncodeError:
                return text
        return text

    def display_menu(self):
        """
        Display the main menu options with colors and emojis
        """
        try:
            menu_text = "\n" + self._cyan("="*60) + "\n"
            menu_text += self._bold(self._cyan("           📝 TODO CLI APPLICATION 📝")) + "\n"
            menu_text += self._cyan("="*60) + "\n"
            menu_text += self._green("1. ➕ Add Task") + "\n"
            menu_text += self._blue("2. 📋 View All Tasks") + "\n"
            menu_text += self._yellow("3. ✅ Mark Task as Complete/Incomplete") + "\n"
            menu_text += self._yellow("4. 📝 Update Task") + "\n"
            menu_text += self._red("5. 🗑️ Delete Task") + "\n"
            menu_text += self._cyan("6. 🚪 Exit") + "\n"
            menu_text += self._cyan("="*60)
            print(menu_text)
        except UnicodeEncodeError:
            # Fallback without emojis
            print("\n" + self._cyan("="*60))
            print(self._bold(self._cyan("           TODO CLI APPLICATION")))
            print(self._cyan("="*60))
            print(self._green("1. Add Task"))
            print(self._blue("2. View All Tasks"))
            print(self._yellow("3. Mark Task as Complete/Incomplete"))
            print(self._yellow("4. Update Task"))
            print(self._red("5. Delete Task"))
            print(self._cyan("6. Exit"))
            print(self._cyan("="*60))

    def get_user_choice(self) -> str:
        """
        Get and validate user menu choice
        """
        while True:
            try:
                choice = input(self._bold("Enter your choice (1-6): ")).strip()
                if choice in ['1', '2', '3', '4', '5', '6']:
                    return choice
                else:
                    print(self._red("❌ Invalid choice. Please enter a number between 1 and 6."))
            except KeyboardInterrupt:
                try:
                    print("\n" + self._yellow("👋 Exiting..."))
                except UnicodeEncodeError:
                    print("\n" + self._yellow("Exiting..."))
                return '6'
            except EOFError:
                try:
                    print("\n" + self._yellow("👋 Exiting..."))
                except UnicodeEncodeError:
                    print("\n" + self._yellow("Exiting..."))
                return '6'

    def add_task(self):
        """
        Handle adding a new task
        """
        try:
            print("\n" + self._green("--- 🆕 Add New Task ---"))
        except UnicodeEncodeError:
            print("\n" + self._green("--- Add New Task ---"))

        try:
            title = input(self._bold("Enter task title: ")).strip()
            if not title:
                print(self._red("❌ Error: Task title cannot be empty."))
                return

            description = input(self._bold("Enter task description (optional): ")).strip()

            task = self.task_service.add_task(title, description)
            try:
                print(self._green(f"✅ Task added successfully with ID: {self._bold(task.id)}"))
            except UnicodeEncodeError:
                print(self._green(f"Task added successfully with ID: {self._bold(task.id)}"))
        except ValueError as e:
            print(self._red(f"❌ Error: {e}"))
        except Exception as e:
            print(self._red(f"❌ An unexpected error occurred: {e}"))

    def view_tasks(self):
        """
        Handle viewing all tasks
        """
        try:
            print("\n" + self._blue("--- 📋 All Tasks ---"))
        except UnicodeEncodeError:
            print("\n" + self._blue("--- All Tasks ---"))

        tasks = self.task_service.get_all_tasks()

        if not tasks:
            try:
                print(self._yellow("📭 No tasks found."))
            except UnicodeEncodeError:
                print(self._yellow("No tasks found."))
            return

        for task in tasks:
            try:
                status_emoji = "✅" if task.completed else "⏳"
                status_text = self._green("Completed") if task.completed else self._yellow("Pending")
                print(f"\n{self._bold('ID:')} {self._cyan(task.id)}")
                print(f"{self._bold('Title:')} {task.title}")
                print(f"{self._bold('Description:')} {task.description}")
                print(f"{self._bold('Status:')} {status_emoji} {status_text}")
            except UnicodeEncodeError:
                status_text = self._green("Completed") if task.completed else self._yellow("Pending")
                print(f"\n{self._bold('ID:')} {self._cyan(task.id)}")
                print(f"{self._bold('Title:')} {task.title}")
                print(f"{self._bold('Description:')} {task.description}")
                print(f"{self._bold('Status:')} {status_text}")
            print(self._cyan("-" * 40))

    def mark_task_complete(self):
        """
        Handle marking a task as complete/incomplete
        """
        try:
            print("\n" + self._yellow("--- ✅ Mark Task Complete/Incomplete ---"))
        except UnicodeEncodeError:
            print("\n" + self._yellow("--- Mark Task Complete/Incomplete ---"))

        if not self._show_tasks_list():
            return

        task_id = input(self._bold("Enter the task ID: ")).strip()
        if not task_id:
            print(self._red("❌ Error: Task ID cannot be empty."))
            return

        try:
            success = self.task_service.toggle_task_status(task_id)
            if success:
                task = self.task_service.get_task(task_id)
                status = "completed" if task.completed else "incomplete"
                try:
                    status_emoji = "✅" if task.completed else "⏳"
                    print(self._green(f"✅ Task marked as {status} {status_emoji}"))
                except UnicodeEncodeError:
                    print(self._green(f"Task marked as {status}"))
            else:
                print(self._red(f"❌ Error: Task with ID '{task_id}' not found."))
        except ValueError as e:
            print(self._red(f"❌ Error: {e}"))
        except Exception as e:
            print(self._red(f"❌ An unexpected error occurred: {e}"))

    def update_task(self):
        """
        Handle updating an existing task
        """
        try:
            print("\n" + self._yellow("--- 📝 Update Task ---"))
        except UnicodeEncodeError:
            print("\n" + self._yellow("--- Update Task ---"))

        if not self._show_tasks_list():
            return

        task_id = input(self._bold("Enter the task ID to update: ")).strip()
        if not task_id:
            print(self._red("❌ Error: Task ID cannot be empty."))
            return

        # Check if task exists
        if not self.task_service.validate_task_id(task_id):
            print(self._red(f"❌ Error: Task with ID '{task_id}' not found."))
            return

        print(f"{self._bold('Current task details (ID:')} {self._cyan(task_id)}{self._bold('):')}")
        task = self.task_service.get_task(task_id)
        print(f"{self._bold('Title:')} {task.title}")
        print(f"{self._bold('Description:')} {task.description}")

        new_title = input(f"{self._bold(f'Enter new title (leave blank to keep \'{task.title}\'): ')}").strip()
        new_title = new_title if new_title else None

        new_description = input(f"{self._bold(f'Enter new description (leave blank to keep \'{task.description}\'): ')}").strip()
        new_description = new_description if new_description else None

        try:
            success = self.task_service.update_task(task_id, new_title, new_description)
            if success:
                try:
                    print(self._green("✅ Task updated successfully."))
                except UnicodeEncodeError:
                    print(self._green("Task updated successfully."))
            else:
                print(self._red("❌ Failed to update task."))
        except ValueError as e:
            print(self._red(f"❌ Error: {e}"))
        except Exception as e:
            print(self._red(f"❌ An unexpected error occurred: {e}"))

    def delete_task(self):
        """
        Handle deleting a task
        """
        try:
            print("\n" + self._red("--- 🗑️ Delete Task ---"))
        except UnicodeEncodeError:
            print("\n" + self._red("--- Delete Task ---"))

        if not self._show_tasks_list():
            return

        task_id = input(self._bold("Enter the task ID to delete: ")).strip()
        if not task_id:
            print(self._red("❌ Error: Task ID cannot be empty."))
            return

        confirm = input(f"{self._bold(f'Are you sure you want to delete task \'{task_id}\'? (y/N): ')}").strip().lower()
        if confirm != 'y':
            try:
                print(self._yellow("⚠️ Task deletion cancelled."))
            except UnicodeEncodeError:
                print(self._yellow("Task deletion cancelled."))
            return

        try:
            success = self.task_service.delete_task(task_id)
            if success:
                try:
                    print(self._green("✅ Task deleted successfully."))
                except UnicodeEncodeError:
                    print(self._green("Task deleted successfully."))
            else:
                print(self._red(f"❌ Error: Task with ID '{task_id}' not found."))
        except Exception as e:
            print(self._red(f"❌ An unexpected error occurred: {e}"))

    def _show_tasks_list(self) -> bool:
        """
        Helper method to show tasks list and return whether there are tasks
        """
        tasks = self.task_service.get_all_tasks()
        if not tasks:
            try:
                print(self._yellow("📭 No tasks found."))
            except UnicodeEncodeError:
                print(self._yellow("No tasks found."))
            return False

        try:
            print(self._blue("📋 Current tasks:"))
        except UnicodeEncodeError:
            print(self._blue("Current tasks:"))

        for task in tasks:
            try:
                status_emoji = "✅" if task.completed else "⏳"
                status_color = self._green if task.completed else self._yellow
                print(f"  {self._cyan(task.id)}: {task.title} [{status_color(status_emoji)}]")
            except UnicodeEncodeError:
                status_color = self._green if task.completed else self._yellow
                print(f"  {self._cyan(task.id)}: {task.title} [{status_color('status')}]")
        return True

    def run(self):
        """
        Main application loop
        """
        try:
            print(self._green("🎉 Welcome to the Todo CLI Application! 🎉"))
        except UnicodeEncodeError:
            print(self._green("Welcome to the Todo CLI Application!"))

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.mark_task_complete()
            elif choice == '4':
                self.update_task()
            elif choice == '5':
                self.delete_task()
            elif choice == '6':
                try:
                    print(self._cyan("👋 Thank you for using the Todo CLI Application. Goodbye!"))
                except UnicodeEncodeError:
                    print(self._cyan("Thank you for using the Todo CLI Application. Goodbye!"))
                break


def main():
    """
    Main entry point for the application
    """
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()